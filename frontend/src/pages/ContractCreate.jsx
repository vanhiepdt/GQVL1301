import React, { useState, useEffect } from 'react';
import { Form, Input, InputNumber, DatePicker, Select, Button, Card, Row, Col, message, Checkbox, Radio } from 'antd';
import { EditOutlined } from '@ant-design/icons';
import { useNavigate } from 'react-router-dom';
import { contractAPI, masterDataAPI } from '../services/api';
import dayjs from 'dayjs';

const ContractCreate = () => {
  const [form] = Form.useForm();
  const [loading, setLoading] = useState(false);
  
  // Master data
  const [provinces, setProvinces] = useState([]);
  const [communes, setCommunes] = useState([]);
  const [villages, setVillages] = useState([]);
  
  // Branch office
  const [branchOffices, setBranchOffices] = useState([]);
  const [selectedBranchOffice, setSelectedBranchOffice] = useState(null);
  const [representatives, setRepresentatives] = useState([]);
  const [hasAuthorization, setHasAuthorization] = useState(false);
  const [transactionDateDisplay, setTransactionDateDisplay] = useState('');
  
  // Location
  const [lastProvinceId, setLastProvinceId] = useState(null);
  const [isEditingProvince, setIsEditingProvince] = useState(false);
  const [selectedProvinceId, setSelectedProvinceId] = useState(null);
  const [selectedCommuneId, setSelectedCommuneId] = useState(null);
  const [selectedVillageId, setSelectedVillageId] = useState(null);
  
  // Loan info
  const [loanAmount, setLoanAmount] = useState(0);
  const [loanTerm, setLoanTerm] = useState(12);
  const [disbursementDate, setDisbursementDate] = useState(null);
  const [repaymentPeriod, setRepaymentPeriod] = useState(12);
  const [finalRepaymentDate, setFinalRepaymentDate] = useState(null);
  const [amountInWords, setAmountInWords] = useState('');
  const [contractDate, setContractDate] = useState(dayjs());

  // ID card expiry
  const [idCardExpiry, setIdCardExpiry] = useState(null);
  const [isIdCardExpired, setIsIdCardExpired] = useState(false);
  
  const navigate = useNavigate();

  useEffect(() => {
    fetchProvinces();
    loadLastProvince();
  }, []);

  const loadLastProvince = () => {
    const saved = localStorage.getItem('lastProvinceId');
    if (saved) {
      setLastProvinceId(parseInt(saved));
    }
  };

  const saveLastProvince = (provinceId) => {
    localStorage.setItem('lastProvinceId', provinceId.toString());
    setLastProvinceId(provinceId);
  };

  const fetchProvinces = async () => {
    try {
      const response = await masterDataAPI.getProvinces();
      setProvinces(response.data);
      
      // Auto-select last province if exists
      const saved = localStorage.getItem('lastProvinceId');
      if (saved && response.data.length > 0) {
        const provinceId = parseInt(saved);
        setSelectedProvinceId(provinceId);
        form.setFieldsValue({ province_id: provinceId });
        fetchBranchOffices(provinceId);
      }
    } catch (error) {
      message.error('Không thể tải danh sách tỉnh');
    }
  };

  const fetchCommunes = async (branchOfficeId) => {
    if (!branchOfficeId) {
      setCommunes([]);
      setVillages([]);
      return;
    }

    try {
      const response = await masterDataAPI.getCommunes(branchOfficeId);
      setCommunes(response.data);
      setVillages([]);
      form.setFieldsValue({ commune_id: undefined, village_id: undefined });
    } catch (error) {
      message.error('Không thể tải danh sách xã');
    }
  };

  const fetchVillages = async (communeId) => {
    try {
      const response = await masterDataAPI.getVillages(communeId);
      setVillages(response.data);
      form.setFieldsValue({ village_id: undefined });
    } catch (error) {
      message.error('Không thể tải danh sách thôn');
    }
  };

  const fetchBranchOffices = async (provinceId) => {
    if (!provinceId) {
      setBranchOffices([]);
      setRepresentatives([]);
      return;
    }

    try {
      const response = await masterDataAPI.getBranchOffices(provinceId);
      setBranchOffices(response.data);

      if (response.data.length === 0) {
        setRepresentatives([]);
        form.setFieldsValue({
          branch_office_id: undefined,
          branch_office_name: '',
          branch_office_address: '',
          branch_office_phone: '',
          branch_office_representative_name: undefined,
          branch_office_representative_position: '',
          branch_office_has_authorization: false,
          branch_office_authorization_number: '',
        });
      } else {
        // Auto-select first branch office
        const firstOffice = response.data[0];
        setSelectedBranchOffice(firstOffice);
        setRepresentatives(firstOffice.representatives || []);

        // Find default representative
        const defaultRep = firstOffice.representatives?.find(r => r.is_default);
        const repToUse = defaultRep || firstOffice.representatives?.[0];

        if (repToUse) {
          const hasAuth = !!repToUse.authorization_letter;
          setHasAuthorization(hasAuth);
          form.setFieldsValue({
            branch_office_id: firstOffice.id,
            branch_office_name: firstOffice.name,
            branch_office_address: firstOffice.address,
            branch_office_phone: firstOffice.phone,
            branch_office_representative_name: repToUse.name,
            branch_office_representative_position: repToUse.position,
            branch_office_has_authorization: hasAuth,
            branch_office_authorization_number: repToUse.authorization_letter || '',
          });
        } else {
          form.setFieldsValue({
            branch_office_id: firstOffice.id,
            branch_office_name: firstOffice.name,
            branch_office_address: firstOffice.address,
            branch_office_phone: firstOffice.phone,
            branch_office_representative_name: undefined,
            branch_office_representative_position: '',
            branch_office_has_authorization: false,
            branch_office_authorization_number: '',
          });
          setHasAuthorization(false);
        }

        // Auto-fetch communes for first branch office
        fetchCommunes(firstOffice.id);
      }
    } catch (error) {
      message.error('Không thể tải danh sách phòng giao dịch');
    }
  };

  const handleBranchOfficeSelect = (value) => {
    const office = branchOffices.find(o => o.id === value);
    if (office) {
      setSelectedBranchOffice(office);
      setRepresentatives(office.representatives || []);

      // Find default representative
      const defaultRep = office.representatives?.find(r => r.is_default);
      const repToUse = defaultRep || office.representatives?.[0];

      if (repToUse) {
        const hasAuth = !!repToUse.authorization_letter;
        setHasAuthorization(hasAuth);
        form.setFieldsValue({
          branch_office_id: value,
          branch_office_name: office.name,
          branch_office_address: office.address,
          branch_office_phone: office.phone,
          branch_office_representative_name: repToUse.name,
          branch_office_representative_position: repToUse.position,
          branch_office_has_authorization: hasAuth,
          branch_office_authorization_number: repToUse.authorization_letter || '',
        });
      } else {
        form.setFieldsValue({
          branch_office_id: value,
          branch_office_name: office.name,
          branch_office_address: office.address,
          branch_office_phone: office.phone,
          branch_office_representative_name: undefined,
          branch_office_representative_position: '',
          branch_office_has_authorization: false,
          branch_office_authorization_number: '',
        });
        setHasAuthorization(false);
      }

      // Fetch communes for this branch office
      fetchCommunes(value);
    }
  };

  const handleRepresentativeSelect = (value) => {
    const rep = representatives.find(r => r.name === value);
    if (rep) {
      const hasAuth = !!rep.authorization_letter;
      setHasAuthorization(hasAuth);
      form.setFieldsValue({
        branch_office_representative_name: rep.name,
        branch_office_representative_position: rep.position,
        branch_office_has_authorization: hasAuth,
        branch_office_authorization_number: rep.authorization_letter || '',
      });
    }
  };

  const calculateRepaymentPeriod = (termMonths) => {
    if (termMonths <= 24) {
      return termMonths;
    } else if (termMonths <= 60) {
      return 24;
    } else {
      return 36;
    }
  };

  const handleLoanTermChange = (value) => {
    setLoanTerm(value);
    const period = calculateRepaymentPeriod(value);
    setRepaymentPeriod(period);

    if (disbursementDate) {
      const finalDate = dayjs(disbursementDate).add(value, 'month');
      setFinalRepaymentDate(finalDate);
    }
  };

  const handleDisbursementDateChange = (date) => {
    setDisbursementDate(date);

    if (date && loanTerm) {
      const finalDate = dayjs(date).add(loanTerm, 'month');
      setFinalRepaymentDate(finalDate);
    }
  };

  const handleVillageChange = async (villageId) => {
    setSelectedVillageId(villageId);

    // Fetch default dates from backend
    try {
      const response = await masterDataAPI.getDefaultDates(villageId);
      const { disbursement_date, contract_date } = response.data;

      // Set disbursement date
      const disbursementDayjs = dayjs(disbursement_date);
      setDisbursementDate(disbursementDayjs);
      form.setFieldsValue({ disbursement_date: disbursementDayjs });

      // Set transaction date display (same as disbursement date)
      const transactionDateStr = disbursementDayjs.format('DD/MM/YYYY');
      setTransactionDateDisplay(transactionDateStr);
      form.setFieldsValue({ transaction_date: disbursementDayjs });

      // Set contract date
      const contractDayjs = dayjs(contract_date);
      setContractDate(contractDayjs);
      form.setFieldsValue({ contract_date: contractDayjs });

      // Calculate final repayment date if loan term is set
      if (loanTerm) {
        const finalDate = disbursementDayjs.add(loanTerm, 'month');
        setFinalRepaymentDate(finalDate);
      }

      message.success('Đã tự động điền ngày giải ngân và ngày hợp đồng');
    } catch (error) {
      message.error('Không thể tải ngày mặc định');
    }
  };

  const numberToVietnameseWords = (num) => {
    if (num === 0) return 'Không đồng';

    const millions = Math.floor(num / 1000000);
    const thousands = Math.floor((num % 1000000) / 1000);

    let result = '';
    if (millions > 0) {
      result += `${millions} triệu`;
    }
    if (thousands > 0) {
      result += (result ? ' ' : '') + `${thousands} nghìn`;
    }
    result += ' đồng';

    return result.charAt(0).toUpperCase() + result.slice(1);
  };

  const handleLoanAmountChange = (value) => {
    setLoanAmount(value);
    if (value) {
      const words = numberToVietnameseWords(value);
      setAmountInWords(words);
    } else {
      setAmountInWords('');
    }
  };

  const calculateIdCardExpiry = (dateOfBirth, issueDate) => {
    if (!dateOfBirth || !issueDate) return null;

    const ageMilestones = [14, 25, 40, 60];
    const birthDate = dayjs(dateOfBirth);
    const issueDateObj = dayjs(issueDate);

    // Tính tuổi tại ngày cấp
    const ageAtIssue = issueDateObj.diff(birthDate, 'year');

    // Tìm mốc tuổi tiếp theo
    let nextMilestone = null;
    for (const milestone of ageMilestones) {
      if (ageAtIssue < milestone) {
        nextMilestone = milestone;
        break;
      }
    }

    // Nếu đã quá 60 tuổi, không có thời hạn
    if (!nextMilestone) {
      return birthDate.add(100, 'year');
    }

    // Kiểm tra xem có cấp trong vòng 2 năm trước mốc không
    const yearsToMilestone = nextMilestone - ageAtIssue;

    if (yearsToMilestone <= 2) {
      // Được dùng đến mốc tiếp theo
      const nextNextMilestone = ageMilestones[ageMilestones.indexOf(nextMilestone) + 1];
      if (nextNextMilestone) {
        return birthDate.add(nextNextMilestone, 'year');
      } else {
        return birthDate.add(100, 'year');
      }
    } else {
      // Dùng đến mốc hiện tại
      return birthDate.add(nextMilestone, 'year');
    }
  };

  const handleIdCardDatesChange = () => {
    const dateOfBirth = form.getFieldValue('date_of_birth');
    const issueDate = form.getFieldValue('id_card_issue_date');

    if (dateOfBirth && issueDate) {
      const expiry = calculateIdCardExpiry(dateOfBirth, issueDate);
      setIdCardExpiry(expiry);

      // Kiểm tra xem đã hết hạn chưa
      const today = dayjs();
      setIsIdCardExpired(expiry && expiry.isBefore(today));
    }
  };

  // Auto-fill current address from location
  useEffect(() => {
    if (selectedProvinceId && selectedCommuneId && selectedVillageId) {
      const province = provinces.find(p => p.id === selectedProvinceId);
      const commune = communes.find(c => c.id === selectedCommuneId);
      const village = villages.find(v => v.id === selectedVillageId);

      if (province && commune && village) {
        const address = `Thôn ${village.name}, ${commune.name}, ${province.name}`;
        form.setFieldsValue({ current_address: address });
      }
    }
  }, [selectedProvinceId, selectedCommuneId, selectedVillageId, provinces, communes, villages, form]);

  const onFinish = async (values) => {
    setLoading(true);
    try {
      // Validate required fields
      if (!finalRepaymentDate) {
        message.error('Vui lòng chọn ngày giải ngân và thời hạn vay');
        setLoading(false);
        return;
      }

      // Save last province
      saveLastProvince(values.province_id);

      // Prepare contract data
      const data = {
        branch_office_info: {
          name: values.branch_office_name,
          address: values.branch_office_address,
          phone: values.branch_office_phone,
          representative_name: values.branch_office_representative_name,
          representative_position: values.branch_office_representative_position,
          has_authorization: values.branch_office_has_authorization || false,
          authorization_number: values.branch_office_authorization_number || null,
        },
        borrower_info: {
          full_name: values.full_name,
          id_card_number: values.id_card_number,
          id_card_type: values.id_card_type,
          id_card_issue_date: values.id_card_issue_date.format('YYYY-MM-DD'),
          id_card_issue_place: values.id_card_issue_place || 'Cục Cảnh sát ĐKQL cư trú và DLQG về dân cư',
          date_of_birth: values.date_of_birth.format('YYYY-MM-DD'),
          phone: values.phone,
          current_address: values.current_address,
          residence_type: values.residence_type,
        },
        loan_info: {
          amount: values.amount,
          term_months: loanTerm,
          repayment_period_months: repaymentPeriod,
          employees_created: values.employees_created,
          purpose: values.purpose,
          disbursement_date: values.disbursement_date.format('YYYY-MM-DD'),
          final_repayment_date: finalRepaymentDate.format('YYYY-MM-DD'),
        },
        location_info: {
          province_id: values.province_id,
          commune_id: values.commune_id,
          village_id: values.village_id,
        },
        contract_date: contractDate.format('YYYY-MM-DD'),
        transaction_date: values.transaction_date ? values.transaction_date.format('YYYY-MM-DD') : null,
      };

      const response = await contractAPI.create(data);
      message.success('Tạo hợp đồng thành công!');
      navigate(`/contracts/${response.data.id}`);
    } catch (error) {
      console.error('Error creating contract:', error);

      // Show detailed error message
      let errorMessage = 'Có lỗi xảy ra khi tạo hợp đồng';
      if (error.response?.data?.detail) {
        if (typeof error.response.data.detail === 'string') {
          errorMessage = error.response.data.detail;
        } else if (Array.isArray(error.response.data.detail)) {
          errorMessage = error.response.data.detail.map(e => e.msg).join(', ');
        }
      }

      message.error(errorMessage, 5); // Show for 5 seconds
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ padding: '24px' }}>
      <Card title="Tạo hợp đồng mới">
        <Form
          form={form}
          layout="vertical"
          onFinish={onFinish}
          initialValues={{
            employees_created: 1,
            residence_type: 'Thường trú',
            id_card_issue_place: 'Cục Cảnh sát ĐKQL cư trú và DLQG về dân cư',
          }}
        >
          {/* Location Info - MOVED TO TOP */}
          <Card
            title="Thông tin địa điểm"
            style={{ marginBottom: 16 }}
            extra={
              lastProvinceId && !isEditingProvince && (
                <Button
                  icon={<EditOutlined />}
                  onClick={() => setIsEditingProvince(true)}
                >
                  Sửa tỉnh
                </Button>
              )
            }
          >
            {/* Row 1: Tỉnh */}
            <Row gutter={16}>
              <Col span={24}>
                <Form.Item
                  label="Tỉnh"
                  name="province_id"
                  rules={[{ required: true, message: 'Vui lòng chọn tỉnh' }]}
                >
                  <Select
                    placeholder="Chọn tỉnh"
                    onChange={(value) => {
                      setSelectedProvinceId(value);
                      fetchBranchOffices(value);
                      setCommunes([]);
                      setVillages([]);
                      form.setFieldsValue({
                        branch_office_id: undefined,
                        commune_id: undefined,
                        village_id: undefined
                      });
                      saveLastProvince(value);
                    }}
                    showSearch
                    optionFilterProp="children"
                    disabled={lastProvinceId && !isEditingProvince}
                    style={{ opacity: lastProvinceId && !isEditingProvince ? 0.6 : 1 }}
                  >
                    {provinces.map(province => (
                      <Select.Option key={province.id} value={province.id}>
                        {province.name}
                      </Select.Option>
                    ))}
                  </Select>
                </Form.Item>
              </Col>
            </Row>

            {/* Row 2: Phòng giao dịch */}
            {branchOffices.length >= 1 && (
              <Row gutter={16}>
                <Col span={24}>
                  <Form.Item
                    label="Chọn phòng giao dịch"
                    name="branch_office_id"
                    rules={[{ required: true, message: 'Vui lòng chọn phòng giao dịch' }]}
                  >
                    <Select
                      placeholder="Chọn phòng giao dịch"
                      onChange={handleBranchOfficeSelect}
                      disabled={!selectedProvinceId}
                    >
                      {branchOffices.map(office => (
                        <Select.Option key={office.id} value={office.id}>
                          {office.name} - {office.address}
                        </Select.Option>
                      ))}
                    </Select>
                  </Form.Item>
                </Col>
              </Row>
            )}

            {/* Row 3: Xã/Phường và Thôn */}
            <Row gutter={16}>
              <Col span={12}>
                <Form.Item
                  label="Xã/Phường"
                  name="commune_id"
                  rules={[{ required: true, message: 'Vui lòng chọn xã' }]}
                >
                  <Select
                    placeholder="Chọn xã/phường"
                    onChange={(value) => {
                      setSelectedCommuneId(value);
                      fetchVillages(value);
                    }}
                    showSearch
                    optionFilterProp="children"
                    disabled={communes.length === 0}
                  >
                    {communes.map(commune => (
                      <Select.Option key={commune.id} value={commune.id}>
                        {commune.name}
                      </Select.Option>
                    ))}
                  </Select>
                </Form.Item>
              </Col>
              <Col span={12}>
                <Form.Item
                  label="Thôn"
                  name="village_id"
                  rules={[{ required: true, message: 'Vui lòng chọn thôn' }]}
                >
                  <Select
                    placeholder="Chọn thôn"
                    onChange={handleVillageChange}
                    showSearch
                    optionFilterProp="children"
                    disabled={villages.length === 0}
                  >
                    {villages.map(village => (
                      <Select.Option key={village.id} value={village.id}>
                        {village.name}
                      </Select.Option>
                    ))}
                  </Select>
                </Form.Item>
              </Col>
            </Row>

            {/* Row 4: Ngày giao dịch và Ngày hợp đồng */}
            <Row gutter={16}>
              <Col span={12}>
                <Form.Item
                  label="Ngày giao dịch (Ngày giải ngân)"
                >
                  <Input
                    value={transactionDateDisplay}
                    disabled
                    style={{ width: '100%' }}
                    placeholder="Chọn thôn để tự động điền"
                  />
                </Form.Item>
                <Form.Item name="transaction_date" hidden>
                  <DatePicker />
                </Form.Item>
              </Col>
              <Col span={12}>
                <Form.Item
                  label="Ngày hợp đồng"
                  name="contract_date"
                  initialValue={dayjs()}
                  rules={[{ required: true, message: 'Vui lòng chọn ngày hợp đồng' }]}
                >
                  <DatePicker
                    style={{ width: '100%' }}
                    format="DD/MM/YYYY"
                    onChange={(date) => setContractDate(date)}
                  />
                </Form.Item>
              </Col>
            </Row>
          </Card>

          {/* Branch Office Section */}
          <Card
            title="Thông tin Phòng giao dịch"
            style={{ marginBottom: 16 }}
          >
            <Row gutter={16}>
              <Col span={12}>
                <Form.Item
                  label="Tên Phòng giao dịch"
                  name="branch_office_name"
                  rules={[{ required: true, message: 'Vui lòng nhập tên phòng giao dịch' }]}
                >
                  <Input disabled />
                </Form.Item>
              </Col>
              <Col span={12}>
                <Form.Item
                  label="Địa chỉ PGD"
                  name="branch_office_address"
                  rules={[{ required: true, message: 'Vui lòng nhập địa chỉ' }]}
                >
                  <Input disabled />
                </Form.Item>
              </Col>
            </Row>

            <Row gutter={16}>
              <Col span={8}>
                <Form.Item
                  label="Điện thoại PGD"
                  name="branch_office_phone"
                  rules={[{ required: true, message: 'Vui lòng nhập số điện thoại' }]}
                >
                  <Input disabled />
                </Form.Item>
              </Col>
              <Col span={8}>
                <Form.Item
                  label="Người đại diện"
                  name="branch_office_representative_name"
                  rules={[{ required: true, message: 'Vui lòng chọn người đại diện' }]}
                >
                  <Select
                    placeholder="Chọn người đại diện"
                    onChange={handleRepresentativeSelect}
                    disabled={representatives.length === 0}
                  >
                    {representatives.map((rep, index) => (
                      <Select.Option key={index} value={rep.name}>
                        {rep.name}
                      </Select.Option>
                    ))}
                  </Select>
                </Form.Item>
              </Col>
              <Col span={8}>
                <Form.Item
                  label="Chức vụ"
                  name="branch_office_representative_position"
                  rules={[{ required: true, message: 'Vui lòng nhập chức vụ' }]}
                >
                  <Input disabled />
                </Form.Item>
              </Col>
            </Row>

            <Row gutter={16}>
              <Col span={12}>
                <Form.Item
                  label="Giấy ủy quyền"
                  name="branch_office_has_authorization"
                  valuePropName="checked"
                >
                  <Checkbox disabled>
                    Có giấy ủy quyền
                  </Checkbox>
                </Form.Item>
              </Col>
              {hasAuthorization && (
                <Col span={12}>
                  <Form.Item
                    label="Số giấy ủy quyền"
                    name="branch_office_authorization_number"
                  >
                    <Input disabled />
                  </Form.Item>
                </Col>
              )}
            </Row>
          </Card>

          {/* Borrower Info Section */}
          <Card title="Thông tin người vay" style={{ marginBottom: 16 }}>
            <Row gutter={16}>
              <Col span={12}>
                <Form.Item
                  label="Họ và tên"
                  name="full_name"
                  rules={[{ required: true, message: 'Vui lòng nhập họ tên' }]}
                >
                  <Input />
                </Form.Item>
              </Col>
              <Col span={12}>
                <Form.Item
                  label="Ngày sinh"
                  name="date_of_birth"
                  rules={[{ required: true, message: 'Vui lòng chọn ngày sinh' }]}
                >
                  <DatePicker
                    style={{ width: '100%' }}
                    format="DD/MM/YYYY"
                    onChange={handleIdCardDatesChange}
                  />
                </Form.Item>
              </Col>
            </Row>

            <Row gutter={16}>
              <Col span={12}>
                <Form.Item
                  label="Loại giấy tờ"
                  name="id_card_type"
                  rules={[{ required: true, message: 'Vui lòng chọn loại giấy tờ' }]}
                >
                  <Radio.Group>
                    <Radio value="Thẻ căn cước công dân">Thẻ căn cước công dân</Radio>
                    <Radio value="Thẻ căn cước">Thẻ căn cước</Radio>
                  </Radio.Group>
                </Form.Item>
              </Col>
              <Col span={12}>
                <Form.Item
                  label="Số CMND/CCCD"
                  name="id_card_number"
                  rules={[{ required: true, message: 'Vui lòng nhập số CMND/CCCD' }]}
                >
                  <Input />
                </Form.Item>
              </Col>
            </Row>

            <Row gutter={16}>
              <Col span={6}>
                <Form.Item
                  label="Ngày cấp"
                  name="id_card_issue_date"
                  rules={[{ required: true, message: 'Vui lòng chọn ngày cấp' }]}
                >
                  <DatePicker
                    style={{ width: '100%' }}
                    format="DD/MM/YYYY"
                    onChange={handleIdCardDatesChange}
                  />
                </Form.Item>
              </Col>
              <Col span={6}>
                <Form.Item label="Thời hạn">
                  <Input
                    value={idCardExpiry ? idCardExpiry.format('DD/MM/YYYY') : ''}
                    disabled
                    placeholder="Tự động tính"
                    style={{
                      color: isIdCardExpired ? 'red' : 'inherit',
                      fontWeight: isIdCardExpired ? 'bold' : 'normal'
                    }}
                  />
                  {isIdCardExpired && (
                    <div style={{ color: 'red', fontSize: 12, marginTop: 4 }}>
                      ⚠️ Đã hết hạn
                    </div>
                  )}
                </Form.Item>
              </Col>
              <Col span={6}>
                <Form.Item
                  label="Nơi cấp"
                  name="id_card_issue_place"
                >
                  <Input placeholder="Cục Cảnh sát ĐKQL cư trú và DLQG về dân cư" />
                </Form.Item>
              </Col>
              <Col span={6}>
                <Form.Item
                  label="Số điện thoại"
                  name="phone"
                  rules={[{ required: true, message: 'Vui lòng nhập số điện thoại' }]}
                >
                  <Input />
                </Form.Item>
              </Col>
            </Row>

            <Row gutter={16}>
              <Col span={16}>
                <Form.Item
                  label="Địa chỉ hiện tại"
                  name="current_address"
                  rules={[{ required: true, message: 'Vui lòng nhập địa chỉ' }]}
                >
                  <Input placeholder="Sẽ tự động điền sau khi chọn địa điểm" />
                </Form.Item>
              </Col>
              <Col span={8}>
                <Form.Item
                  label="Loại cư trú"
                  name="residence_type"
                  rules={[{ required: true, message: 'Vui lòng chọn loại cư trú' }]}
                >
                  <Radio.Group>
                    <Radio value="Thường trú">Thường trú</Radio>
                    <Radio value="Tạm trú">Tạm trú</Radio>
                  </Radio.Group>
                </Form.Item>
              </Col>
            </Row>
          </Card>

          {/* Loan Info Section */}
          <Card title="Thông tin khoản vay" style={{ marginBottom: 16 }}>
            <Row gutter={16}>
              <Col span={12}>
                <Form.Item
                  label="Số tiền vay (VNĐ)"
                  name="amount"
                  rules={[{ required: true, message: 'Vui lòng nhập số tiền vay' }]}
                >
                  <InputNumber
                    style={{ width: '100%' }}
                    min={0}
                    formatter={value => `${value}`.replace(/\B(?=(\d{3})+(?!\d))/g, ',')}
                    parser={value => value.replace(/\$\s?|(,*)/g, '')}
                    onChange={handleLoanAmountChange}
                  />
                </Form.Item>
                {amountInWords && (
                  <div style={{ marginTop: -16, marginBottom: 16, color: '#666', fontSize: 12 }}>
                    Bằng chữ: {amountInWords}
                  </div>
                )}
              </Col>
              <Col span={12}>
                <Form.Item
                  label="Mục đích vay"
                  name="purpose"
                  rules={[{ required: true, message: 'Vui lòng nhập mục đích vay' }]}
                >
                  <Input.TextArea rows={2} />
                </Form.Item>
              </Col>
            </Row>

            <Row gutter={16}>
              <Col span={8}>
                <Form.Item
                  label="Thời hạn vay (tháng)"
                  name="term_months"
                  initialValue={12}
                  rules={[{ required: true, message: 'Vui lòng nhập thời hạn vay' }]}
                >
                  <InputNumber
                    style={{ width: '100%' }}
                    min={1}
                    max={120}
                    onChange={handleLoanTermChange}
                  />
                </Form.Item>
              </Col>
              <Col span={8}>
                <Form.Item label="Kỳ hạn trả nợ gốc (tháng/kỳ)">
                  <Input value={repaymentPeriod} disabled />
                </Form.Item>
              </Col>
              <Col span={8}>
                <Form.Item
                  label="Số người tạo việc làm"
                  name="employees_created"
                  rules={[{ required: true, message: 'Vui lòng chọn số người' }]}
                >
                  <Select>
                    {[1, 2, 3, 4, 5, 6, 7, 8, 9, 10].map(num => (
                      <Select.Option key={num} value={num}>{num}</Select.Option>
                    ))}
                  </Select>
                </Form.Item>
              </Col>
            </Row>

            <Row gutter={16}>
              <Col span={12}>
                <Form.Item
                  label="Ngày giải ngân"
                  name="disbursement_date"
                  rules={[{ required: true, message: 'Vui lòng chọn ngày giải ngân' }]}
                >
                  <DatePicker
                    style={{ width: '100%' }}
                    format="DD/MM/YYYY"
                    onChange={handleDisbursementDateChange}
                  />
                </Form.Item>
              </Col>
              <Col span={12}>
                <Form.Item label="Hạn trả nợ cuối cùng">
                  <Input
                    value={finalRepaymentDate ? finalRepaymentDate.format('DD/MM/YYYY') : ''}
                    disabled
                    placeholder="Sẽ tự động tính"
                  />
                </Form.Item>
              </Col>
            </Row>
          </Card>

          <Form.Item>
            <Button type="primary" htmlType="submit" loading={loading} size="large">
              Tạo hợp đồng
            </Button>
          </Form.Item>
        </Form>
      </Card>
    </div>
  );
};

export default ContractCreate;

